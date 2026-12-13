---
type: "Dataset"
title: "Unidades Fisiográficas en el municipio de Cochabamba - PTDI"
description: "El mapa muestra las unidades fisiográficas del Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/metadata.json"
    title: "Metadatos de infospie:layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Fisiográficas en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53550
      sha256: "2ee45fe7ee2fc67ba0619fe59675ab8371a9cb4db6e2b4c52c5548d5d2ceaa1d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 156900
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75555
      sha256: "d868c45f8b6718237a43084cbeb2ab83a84ff3d05503da01f03d920860c4a699"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280703, -17.53119, -66.06952, -17.257306]
---

# Unidades Fisiográficas en el municipio de Cochabamba - PTDI

El mapa muestra las unidades fisiográficas del Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-66.280703, -17.53119, -66.06952, -17.257306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_en_el_munic_d907f936294e`).
[^metadata]: Metadatos de infospie:layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_en_el_municipio_de_cochaba_hvucn/datapackage.json`).
