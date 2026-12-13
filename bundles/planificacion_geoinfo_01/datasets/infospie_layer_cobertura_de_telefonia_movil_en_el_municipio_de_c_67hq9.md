---
type: "Dataset"
title: "Cobertura de telefonía móvil en el municipio de Cochabamba - PTDI"
description: "El mapa muestra la cobertura de redes de telefonía móvil en el Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de telefonía móvil en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81252
      sha256: "03470d9168364f6410d5aa40731813ee9b8e6981f7132399bcfce442dcbf9ac1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 316279
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119207
      sha256: "c740d3c28de2a721941967e1b7e98d55edc3c60b12e2646d0ce9331ed5faa68d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.53119, -66.06952, -17.257306]
---

# Cobertura de telefonía móvil en el municipio de Cochabamba - PTDI

El mapa muestra la cobertura de redes de telefonía móvil en el Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-66.280703, -17.53119, -66.06952, -17.257306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_telefonia_movil_en_el_887bbc9bb537`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_telefonia_movil_en_el_municipio_de_c_67hq9/datapackage.json`).
