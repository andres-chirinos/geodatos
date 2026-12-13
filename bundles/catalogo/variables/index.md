# Variables semánticas (Contract-First)

- [Clave de Geoservidor (`geoserver`)](geoserver.md) — `/datasets/datapackage.json#paquetes_archivados/geoserver`
- [Código EPSG (`epsg`)](epsg.md) — `/datasets/datapackage.json#paquetes_archivados/epsg`
- [Identificador de Ítem en Archive.org (`archive_item`)](archive_item.md) — `/datasets/datapackage.json#paquetes_archivados/archive_item`
- [Indicador de Normalización (`normalizado`)](normalizado.md) — `/datasets/datapackage.json#paquetes_archivados/normalizado`

## Schema Index

> _Unsigned derived view synthesized from local data contract._

| Resource | Column | Type | Local Variable | Relation |
| :--- | :--- | :--- | :--- | :--- |
| `capas_descubiertas` | `descripcion` | `string` | — | — |
| `capas_descubiertas` | `epsg` | `string` | — | — |
| `capas_descubiertas` | `fecha_encontrado` | `date` | — | — |
| `capas_descubiertas` | `fecha_removido` | `date` | — | — |
| `capas_descubiertas` | `geoserver` | `string` | — | — |
| `capas_descubiertas` | `max_x` | `number` | — | — |
| `capas_descubiertas` | `max_y` | `number` | — | — |
| `capas_descubiertas` | `min_x` | `number` | — | — |
| `capas_descubiertas` | `min_y` | `number` | — | — |
| `capas_descubiertas` | `nombre` | `string` | — | — |
| `capas_descubiertas` | `titulo` | `string` | — | — |
| `capas_descubiertas` | `wfs` | `boolean` | — | — |
| `capas_descubiertas` | `wms` | `boolean` | — | — |
| `catalogo_geobolivia_2021` | `archive_item` | `string` | — | — |
| `catalogo_geobolivia_2021` | `coleccion` | `string` | — | — |
| `catalogo_geobolivia_2021` | `descripcion` | `string` | — | — |
| `catalogo_geobolivia_2021` | `fecha_archivado` | `date` | — | — |
| `catalogo_geobolivia_2021` | `fuente` | `string` | — | — |
| `catalogo_geobolivia_2021` | `geojson_url` | `string` | — | — |
| `catalogo_geobolivia_2021` | `geoparquet_url` | `string` | — | — |
| `catalogo_geobolivia_2021` | `geoserver` | `string` | — | — |
| `catalogo_geobolivia_2021` | `nombre` | `string` | — | — |
| `catalogo_geobolivia_2021` | `size_bytes` | `integer` | — | — |
| `catalogo_geobolivia_2021` | `tiene_map_png` | `boolean` | — | — |
| `catalogo_geobolivia_2021` | `tiene_sample_json` | `boolean` | — | — |
| `catalogo_geobolivia_2021` | `titulo` | `string` | — | — |
| `datasets_evaluados` | `archivado` | `boolean` | — | — |
| `datasets_evaluados` | `bbox_area` | `number` | — | — |
| `datasets_evaluados` | `bytes_estimados` | `integer` | — | — |
| `datasets_evaluados` | `descripcion` | `string` | — | — |
| `datasets_evaluados` | `errores_archivar` | `integer` | — | — |
| `datasets_evaluados` | `errores_evaluar` | `integer` | — | — |
| `datasets_evaluados` | `fallas_wfs_90d` | `integer` | — | — |
| `datasets_evaluados` | `fecha_archivado` | `date` | — | — |
| `datasets_evaluados` | `fecha_ultima_evaluacion` | `date` | — | — |
| `datasets_evaluados` | `fecha_ultimo_archivo_intento` | `date` | — | — |
| `datasets_evaluados` | `geometria_valida` | `boolean` | — | — |
| `datasets_evaluados` | `geoserver` | `string` | — | — |
| `datasets_evaluados` | `n_features` | `integer` | — | — |
| `datasets_evaluados` | `nombre` | `string` | — | — |
| `datasets_evaluados` | `wfs_activo` | `boolean` | — | — |
| `geoservidores_bolivia` | `bundles` | `string` | — | — |
| `geoservidores_bolivia` | `code` | `string` | — | — |
| `geoservidores_bolivia` | `datasets_archivados` | `integer` | — | — |
| `geoservidores_bolivia` | `geoserver` | `string` | — | — |
| `geoservidores_bolivia` | `label` | `string` | — | — |
| `geoservidores_bolivia` | `ows` | `string` | — | — |
| `geoservidores_bolivia` | `publicado` | `boolean` | — | — |
| `geoservidores_bolivia` | `wfs` | `boolean` | — | — |
| `geoservidores_bolivia` | `wms` | `boolean` | — | — |
| `motivos_omision_normalizacion` | `code` | `string` | — | — |
| `motivos_omision_normalizacion` | `description` | `string` | — | — |
| `motivos_omision_normalizacion` | `label` | `string` | — | — |
| `motivos_omision_normalizacion` | `stage` | `string` | — | — |
| `paquetes_archivados` | `archive_item` | `string` | [archive_item.md](archive_item.md) | — |
| `paquetes_archivados` | `bbox_area` | `number` | — | — |
| `paquetes_archivados` | `bytes_geojson` | `integer` | — | — |
| `paquetes_archivados` | `bytes_geoparquet` | `integer` | — | — |
| `paquetes_archivados` | `bytes_pmtiles` | `integer` | — | — |
| `paquetes_archivados` | `descripcion` | `string` | — | — |
| `paquetes_archivados` | `epsg` | `integer` | [epsg.md](epsg.md) | `dct:conformsTo` -> `/classifications/sistemas_referencia_bolivia.md`; `skos:exactMatch` -> `/classifications/sistemas_referencia_bolivia.md` |
| `paquetes_archivados` | `fecha_archivado` | `date` | — | — |
| `paquetes_archivados` | `geoserver` | `string` | [geoserver.md](geoserver.md) | `dct:conformsTo` -> `/classifications/geoservidores_bolivia.md`; `skos:exactMatch` -> `/classifications/geoservidores_bolivia.md` |
| `paquetes_archivados` | `hash` | `string` | — | — |
| `paquetes_archivados` | `n_features` | `integer` | — | — |
| `paquetes_archivados` | `nombre` | `string` | — | — |
| `paquetes_archivados` | `normalizado` | `boolean` | [normalizado.md](normalizado.md) | `dct:conformsTo` -> `/classifications/motivos_omision_normalizacion.md` |
| `paquetes_archivados` | `tiene_legend_png` | `boolean` | — | — |
| `paquetes_archivados` | `tiene_map_png` | `boolean` | — | — |
| `paquetes_archivados` | `tiene_sample_json` | `boolean` | — | — |
| `paquetes_archivados` | `titulo` | `string` | — | — |
| `sistemas_referencia_bolivia` | `code` | `string` | — | — |
| `sistemas_referencia_bolivia` | `epsg_code` | `string` | — | — |
| `sistemas_referencia_bolivia` | `label` | `string` | — | — |
| `sistemas_referencia_bolivia` | `units` | `string` | — | — |
| `sistemas_referencia_bolivia` | `usage_in_geodatos` | `string` | — | — |
| `sistemas_referencia_bolivia` | `zone` | `string` | — | — |
