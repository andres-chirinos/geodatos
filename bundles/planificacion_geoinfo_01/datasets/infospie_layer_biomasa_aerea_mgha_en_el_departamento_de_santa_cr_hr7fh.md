---
type: "Dataset"
title: "Biomasa Aérea (Mg/ha) en el Departamento de Santa Cruz"
description: "El mapa muestra la distribución de biomasa aérea en el departamento de Santa Cruz, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Aérea (Mg/ha) en el Departamento de Santa Cruz"
    alt_label:
      - "infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67726650
      sha256: "8fbe4e160ac18be9c51ca75d9bf6f4792da5222b5d573273dffa56dc26d9a909"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 921873148
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48373155
      sha256: "dac451111c1e3002168c863fad15828318bc62d2a40d172500288e708230688a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.842758, -18.53759, -57.462751, -13.495888]
---

# Biomasa Aérea (Mg/ha) en el Departamento de Santa Cruz

El mapa muestra la distribución de biomasa aérea en el departamento de Santa Cruz, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-64.842758, -18.53759, -57.462751, -13.495888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_916e1af59e1d`).
[^metadata]: Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_santa_cr_hr7fh/datapackage.json`).
