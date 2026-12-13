---
type: "Dataset"
title: "Zonas Inundables del Municipio de Montero - PTDI"
description: "El mapa describe las zonas que se encuentran susceptibles a ser insudadas en el municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/metadata.json"
    title: "Metadatos de infospie:layer_zonas_inundables_del_municipio_de_montero__ptdi_jqq6rk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Inundables del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_zonas_inundables_del_municipio_de_montero__ptdi_jqq6rk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5289
      sha256: "f30ec553e1f5400e4e2fae77a0aef4a0dcfa836c3dca1df6a2d8a02350c8a298"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7054
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20214
      sha256: "290e47e2ed99655509da57701e308c05b9467d1b9b5d0a6b45b5329dcc963b9a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.278566, -17.379669, -63.228725, -17.308929]
---

# Zonas Inundables del Municipio de Montero - PTDI

El mapa describe las zonas que se encuentran susceptibles a ser insudadas  en el municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_zonas_inundables_del_municipio_de_montero__ptdi_jqq6rk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-63.278566, -17.379669, -63.228725, -17.308929]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_inundables_del_municipio_de_c348365c22c5`).
[^metadata]: Metadatos de infospie:layer_zonas_inundables_del_municipio_de_montero__ptdi_jqq6rk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_inundables_del_municipio_de_montero_ptdi_jqq6rk/datapackage.json`).
