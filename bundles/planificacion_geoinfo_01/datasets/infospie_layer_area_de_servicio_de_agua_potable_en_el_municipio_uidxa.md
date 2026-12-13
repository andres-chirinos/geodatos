---
type: "Dataset"
title: "Área de servicio de agua potable en el municipio de Cochabamba - PTDI"
description: "El mapa muestra el área de servicio de agua potable de las empresas SAMAPA y ASICASUDD en el Municipio de Cochabamba, en base al PTDI 2021-2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/metadata.json"
    title: "Metadatos de infospie:layer_area_de_servicio_de_agua_potable_en_el_municipio__uidxa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de servicio de agua potable en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_area_de_servicio_de_agua_potable_en_el_municipio__uidxa"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1336436
      sha256: "d8787db638cdc14578578e7ec5e8700c41bd631b3646707b3736a0b9ace1ced2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5530373
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 377677
      sha256: "3b3bbe6508602e322e349d993fe4fc8cac7bd84321bbee3e680d19e3f0e7262c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.207453, -17.492497, -66.102344, -17.338454]
---

# Área de servicio de agua potable en el municipio de Cochabamba - PTDI

El mapa muestra el área de servicio de agua potable de las empresas SAMAPA y ASICASUDD en el Municipio de Cochabamba, en base al PTDI 2021-2025.

## Ficha técnica

- **Capa original:** `infospie:layer_area_de_servicio_de_agua_potable_en_el_municipio__uidxa`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9455
- **Extensión WGS84:** `[-66.207453, -17.492497, -66.102344, -17.338454]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_servicio_de_agua_potable_e_24d81c3840f0`).
[^metadata]: Metadatos de infospie:layer_area_de_servicio_de_agua_potable_en_el_municipio__uidxa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_servicio_de_agua_potable_en_el_municipio_uidxa/datapackage.json`).
