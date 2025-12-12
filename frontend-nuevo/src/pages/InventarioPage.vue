<template>
    <q-page class="q-pa-md q-gutter-sm">
        <div>
            <transition appear enter-active-class="animated fadeIn" leave-active-class="animated fadeOut">
                <div>
                    <q-space />
                    <q-table dense :rows="data" :columns="columns" :loading="visible"
                        :loading-label="visible ? 'Cargando...' : ''" rows-per-page-label="Filas por página"
                        :no-data-label="visible ? 'No hay datos' : ''"
                        :no-results-label="visible ? 'No hay resultados' : ''"
                        :rows-per-page-options="[10, 15, 20, 25, 50, 0]" v-model:pagination="pagination"
                        title="Inventario" :filter="filter" row-key="uuid">

                        <template v-slot:top-left>
                            <Can I="create" an="Inventario">
                                <q-btn unelevated rounded icon="add" color="primary" @click="creating"
                                    label="Agregar" />
                                <q-space />
                            </Can>
                        </template>

                        <template v-slot:top-right>
                            <q-input dense debounce="300" v-model="filter" placeholder="Buscar">
                                <template v-slot:append>
                                    <q-icon name="search" />
                                </template>
                            </q-input>
                        </template>

                        <template v-slot:body="props">
                            <q-tr :props="props">
                                <q-td key="codigo" :props="props">
                                    {{ props.row.codigo }}
                                </q-td>

                                <q-td key="nombre" :props="props">
                                    {{ props.row.nombre }}
                                </q-td>

                                <q-td key="descripcion" :props="props">
                                    {{ props.row.descripcion }}
                                </q-td>

                                <q-td key="cantidad" :props="props">
                                    {{ props.row.cantidad }}
                                </q-td>

                                <q-td key="precio_unitario" :props="props">
                                    {{ formatCurrency(props.row.precio_unitario) }}
                                </q-td>

                                <q-td key="valor_total" :props="props">
                                    {{ formatCurrency(props.row.valor_total) }}
                                </q-td>

                                <q-td key="categoria" :props="props">
                                    {{ props.row.categoria }}
                                </q-td>

                                <q-td key="estado" :props="props">
                                    <q-badge :color="props.row.estado === 'AC' ? 'green' : 'red'">
                                        {{ props.row.estado === 'AC' ? 'Activo' : 'Inactivo' }}
                                    </q-badge>
                                </q-td>

                                <Can I="update" an="Inventario">
                                    <q-td key="edit" :props="props">
                                        <q-btn round size="xs" color="primary" icon="border_color"
                                            v-on:click="editing(props.row)" />
                                    </q-td>
                                </Can>

                                <Can I="delete" an="Inventario">
                                    <q-td key="delete" :props="props">
                                        <q-btn round size="xs" color="negative" icon="delete_forever"
                                            v-on:click="onDelete(props.row)" />
                                    </q-td>
                                </Can>
                            </q-tr>
                        </template>
                    </q-table>
                </div>
            </transition>

            <q-inner-loading :showing="visible">
                <q-spinner-pie color="primary" size="70px" />
            </q-inner-loading>
        </div>

        <q-dialog v-model="toolbar" persistent>
            <q-card style="width: 700px; max-width: 80vw;">
                <q-card-section class="row items-center">
                    <div class="text-h6">Producto de Inventario</div>
                    <q-space />
                    <q-btn icon="close" flat round dense v-close-popup />
                </q-card-section>

                <q-banner class="bg-grey-3">
                    <template v-slot:avatar>
                        <q-icon name="warning" color="warning" />
                    </template>
                    Los campos marcados con (*) son obligatorios
                </q-banner>

                <q-card-section>
                    <q-form ref="form_ref" @submit.prevent="onSubmit">
                        <div class="row justify-around">
                            <div class="col-md-5">
                                <q-input filled v-model="codigo" label="Código *" lazy-rules
                                    :rules="[val => val && val.length > 0 || 'El campo es obligatorio']" />
                            </div>
                            <div class="col-md-5">
                                <q-input filled v-model="nombre" label="Nombre *" lazy-rules
                                    :rules="[val => val && val.length > 0 || 'El campo es obligatorio']" />
                            </div>
                        </div>
                        <div class="row justify-around">
                            <div class="col-md-11">
                                <q-input filled v-model="descripcion" label="Descripción" type="textarea"
                                    rows="3" />
                            </div>
                        </div>
                        <div class="row justify-around">
                            <div class="col-md-5">
                                <q-input filled v-model.number="cantidad" label="Cantidad *" type="number"
                                    min="0" lazy-rules
                                    :rules="[val => val >= 0 || 'La cantidad debe ser mayor o igual a 0']" />
                            </div>
                            <div class="col-md-5">
                                <q-input filled v-model.number="precio_unitario" label="Precio Unitario *"
                                    type="number" step="0.01" min="0" lazy-rules
                                    :rules="[val => val >= 0 || 'El precio debe ser mayor o igual a 0']" />
                            </div>
                        </div>
                        <div class="row justify-around">
                            <div class="col-md-5">
                                <q-input filled v-model="categoria" label="Categoría *" lazy-rules
                                    :rules="[val => val && val.length > 0 || 'El campo es obligatorio']" />
                            </div>
                            <div class="col-md-5">
                                <q-select filled v-model="estado" :options="estadoOptions" option-value="value"
                                    option-label="label" label="Estado *" lazy-rules
                                    :rules="[val => !!val || 'El campo es obligatorio']" />
                            </div>
                        </div>
                    </q-form>
                </q-card-section>

                <div class="row justify-between">
                    <q-card-actions align="left" class="bg-white text-teal">
                    </q-card-actions>
                    <q-card-actions align="right" class="bg-white text-teal">
                        <q-btn v-if="!isEditing" label="Guardar" @click.prevent="onSubmit" color="primary" />
                        <q-btn v-else label="Actualizar" @click.prevent="onEdit" color="primary" />
                        <q-btn label="Cancelar" v-close-popup color="negative" />
                    </q-card-actions>
                </div>

            </q-card>
        </q-dialog>

    </q-page>
</template>

<style lang="scss"></style>

<script setup>
// Importacion de librerias
import { ref, onMounted } from 'vue'
import { api } from 'src/boot/axios'
import { ability } from 'src/services/ability'
import { useAuthStore } from 'src/stores/auth'
import Swal from 'sweetalert2'

// Constantes
const path = 'core/inventario/'
const auth = useAuthStore()

// Declaracion de variables
const toolbar = ref(false)
const uuid = ref(null)
const codigo = ref(null)
const nombre = ref(null)
const descripcion = ref(null)
const cantidad = ref(0)
const precio_unitario = ref(0)
const categoria = ref(null)
const estado = ref('AC')
const estadoOptions = ref([
    { label: 'Activo', value: 'AC' },
    { label: 'Inactivo', value: 'IN' }
])
const columns = ref([
    { name: 'codigo', align: 'center', label: 'Código', field: 'codigo', sortable: true },
    { name: 'nombre', align: 'center', label: 'Nombre', field: 'nombre', sortable: true },
    { name: 'descripcion', align: 'center', label: 'Descripción', field: 'descripcion', sortable: true },
    { name: 'cantidad', align: 'center', label: 'Cantidad', field: 'cantidad', sortable: true },
    { name: 'precio_unitario', align: 'center', label: 'Precio Unitario', field: 'precio_unitario', sortable: true },
    { name: 'valor_total', align: 'center', label: 'Valor Total', field: 'valor_total', sortable: true },
    { name: 'categoria', align: 'center', label: 'Categoría', field: 'categoria', sortable: true },
    { name: 'estado', align: 'center', label: 'Estado', field: 'estado', sortable: true }
])
const data = ref([])
const filter = ref(null)
const isEditing = ref(false)
const visible = ref(false)
const form_ref = ref(null)
const pagination = ref({ page: 1, rowsPerPage: 10 })
const loadingOnSubmit = ref(false)

onMounted(() => {
    loadTable()
    setColumns()
    if (auth.rol === 'AD') {
        ability.update([
            { action: 'manage', subject: 'all' }
        ])
    }
})

// Funciones
function setColumns() {
    if (ability.can('update', 'Inventario')) {
        columns.value.push({ name: 'edit', align: 'center', label: 'Editar', field: 'edit', sortable: true })
    }
    if (ability.can('delete', 'Inventario')) {
        columns.value.push({ name: 'delete', align: 'center', label: 'Eliminar', field: 'delete', sortable: true })
    }
}

function formatCurrency(value) {
    if (!value) return '$0.00'
    return new Intl.NumberFormat('es-CO', {
        style: 'currency',
        currency: 'COP',
        minimumFractionDigits: 2
    }).format(value)
}

async function onSubmit() {
    const success = await form_ref.value.validate()
    if (!success) return

    loadingOnSubmit.value = true

    try {
        await api.post(path, {
            codigo: codigo.value,
            nombre: nombre.value,
            descripcion: descripcion.value,
            cantidad: cantidad.value,
            precio_unitario: precio_unitario.value,
            categoria: categoria.value,
            estado: estado.value
        })
        toolbar.value = false
        loadTable()
    } catch (error) {
        console.error('Error al guardar:', error)
        Swal.fire({
            title: "Error",
            text: "No se pudo guardar el producto.",
            icon: "error"
        })
    } finally {
        loadingOnSubmit.value = false
    }
}

async function loadTable() {
    visible.value = true
    try {
        const response = await api.get(path)
        data.value = response.data
    } catch (error) {
        console.error('Error al cargar la tabla:', error)
    } finally {
        visible.value = false
    }
}

async function onEdit() {
    const success = await form_ref.value.validate()
    if (!success) return

    loadingOnSubmit.value = true

    try {
        await api.put(path + uuid.value + '/', {
            codigo: codigo.value,
            nombre: nombre.value,
            descripcion: descripcion.value,
            cantidad: cantidad.value,
            precio_unitario: precio_unitario.value,
            categoria: categoria.value,
            estado: estado.value
        })
        toolbar.value = false
        loadTable()
    } catch (error) {
        console.error('Error al editar:', error)
        Swal.fire({
            title: "Error",
            text: "No se pudo actualizar el producto.",
            icon: "error"
        })
    } finally {
        loadingOnSubmit.value = false
    }
}

async function onDelete(row) {
    try {
        const result = await Swal.fire({
            title: "¿Está seguro?",
            text: "No podrá revertir esta acción",
            icon: "warning",
            showCancelButton: true,
            confirmButtonColor: "#3085d6",
            cancelButtonColor: "#d33",
            confirmButtonText: "Sí, eliminar",
            cancelButtonText: "Cancelar"
        })

        if (result.isConfirmed) {
            try {
                await api.delete(path + row.uuid + '/')

                await Swal.fire({
                    title: "¡Eliminado!",
                    text: "El registro ha sido eliminado correctamente.",
                    icon: "success"
                })

                loadTable()
            } catch (apiError) {
                Swal.fire({
                    title: "Error",
                    text: "No se pudo eliminar el registro. Por favor, inténtelo de nuevo.",
                    icon: "error"
                })
                console.error('Error al eliminar:', apiError)
            }
        }
    } catch (error) {
        console.error('Error general en onDelete:', error)
    }
}

function onReset() {
    uuid.value = null
    codigo.value = null
    nombre.value = null
    descripcion.value = null
    cantidad.value = 0
    precio_unitario.value = 0
    categoria.value = null
    estado.value = 'AC'
}

function creating() {
    onReset()
    isEditing.value = false
    toolbar.value = true
}

function editing(row) {
    onReset()
    isEditing.value = true
    uuid.value = row.uuid
    codigo.value = row.codigo
    nombre.value = row.nombre
    descripcion.value = row.descripcion
    cantidad.value = row.cantidad
    precio_unitario.value = row.precio_unitario
    categoria.value = row.categoria
    estado.value = row.estado
    toolbar.value = true
}
</script>
