---
type: "Dataset"
title: "Distribución de Manzanos en el Área Urbana del Municipio de Montero - PTDI"
description: "El mapa muestra la división de manzanos dentro del área urbana del municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/metadata.json"
    title: "Metadatos de infospie:layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución de Manzanos en el Área Urbana del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 257780
      sha256: "76fcd4902a255817b958ae4ce48feeeb30d062f562c4fe01bcc1ec4b6f209fa6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1052557
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166346
      sha256: "d3b97c4b3abab58c830734da621b988b0414ccf25175489dbd1ef9d5cb481caf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.308625, -17.405452, -63.203527, -17.28606]
---

# Distribución de Manzanos en el Área Urbana del Municipio de Montero - PTDI

El mapa muestra la división de manzanos dentro del área urbana del municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1929
- **Extensión WGS84:** `[-63.308625, -17.405452, -63.203527, -17.28606]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_manzanos_en_el_are_702790e9aeff`).
[^metadata]: Metadatos de infospie:layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_manzanos_en_el_area_urbana_del_mu_r8t2x/datapackage.json`).
