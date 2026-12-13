---
type: "Dataset"
title: "Producción Agrícola y Ganadera del Municipio de Montero - PTDI"
description: "El mapa describe las zonas de producción agrícola y ganadera en el municipio de Montero, indicando la titularidad, su clasificación y superficie, según el PTDI 2021 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/metadata.json"
    title: "Metadatos de infospie:layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción Agrícola y Ganadera del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27771
      sha256: "959149ed68ad6706d60d24951de6a6034027304d532b2a105e351d9ccb72cda1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69179
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56659
      sha256: "254d813dbb2c3dcdf8d09d921f396d4ca75d7e7cc5ae63ee2d5f92ebad3f8245"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.329174, -17.421043, -63.128178, -17.254699]
---

# Producción Agrícola y Ganadera del Municipio de Montero - PTDI

El mapa describe las zonas de producción agrícola y ganadera en el municipio de Montero, indicando la titularidad, su clasificación y superficie, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-63.329174, -17.421043, -63.128178, -17.254699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_produccion_agricola_y_ganadera_del_cdd1ca7333e0`).
[^metadata]: Metadatos de infospie:layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_produccion_agricola_y_ganadera_del_municipio_de_m_swuvs/datapackage.json`).
