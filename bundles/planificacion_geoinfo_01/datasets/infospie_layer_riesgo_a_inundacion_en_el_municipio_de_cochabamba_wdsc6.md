---
type: "Dataset"
title: "Riesgo a Inundación en el Municipio de Cochabamba - PTDI"
description: "El mapa muestra las áreas en riesgo de inundación del Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo a Inundación en el Municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6603151
      sha256: "8228d5ccf4278d963611b4aa4046f56b481c7dbcfbb3ef0399b29863ac84562a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21423513
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1455077
      sha256: "9e5bcbf08fe79f59aa51c08c6871b7fead35f9e3b2ffa3ade08df289f37358e0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.502712, -66.07145, -17.257322]
---

# Riesgo a Inundación en el Municipio de Cochabamba - PTDI

El mapa muestra las áreas en riesgo de inundación del Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13435
- **Extensión WGS84:** `[-66.280703, -17.502712, -66.07145, -17.257322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_a_inundacion_en_el_municipi_7a4f6716c63e`).
[^metadata]: Metadatos de infospie:layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_a_inundacion_en_el_municipio_de_cochabamba_wdsc6/datapackage.json`).
