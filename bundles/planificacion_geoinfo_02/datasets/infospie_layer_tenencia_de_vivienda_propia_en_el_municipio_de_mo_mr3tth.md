---
type: "Dataset"
title: "Tenencia de Vivienda Propia en el Municipio de Montero - PTDI"
description: "El mapa muestra el porcentaje de familias que cuentan con una vivienda propias dentro del municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/metadata.json"
    title: "Metadatos de infospie:layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tenencia de Vivienda Propia en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 851346
      sha256: "77d1eca690e0e6c1b4b4ebf01186f5b5b488116c585e26d6c11bf03b85630e0f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2261523
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 270955
      sha256: "a9987e87bc3cddf032aafb221c4c0225ba1265c4890636b5ba43a5005e1c7a19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Tenencia de Vivienda Propia en el Municipio de Montero - PTDI

El mapa muestra el porcentaje de familias que cuentan con una vivienda propias dentro del municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tenencia_de_vivienda_propia_en_el_dc6f0f62f429`).
[^metadata]: Metadatos de infospie:layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tenencia_de_vivienda_propia_en_el_municipio_de_mo_mr3tth/datapackage.json`).
