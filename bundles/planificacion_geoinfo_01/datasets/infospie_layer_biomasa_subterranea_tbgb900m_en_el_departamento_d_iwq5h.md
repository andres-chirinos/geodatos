---
type: "Dataset"
title: "Biomasa Subterránea (tBGB/900m) en el Departamento de La Paz"
description: "El mapa muestra la distribución de biomasa subterránea en el departamento de La Paz, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ec…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Subterránea (tBGB/900m) en el Departamento de La Paz"
    alt_label:
      - "infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40488009
      sha256: "6ec96dc8b32299e4f7f8effe8af2dcff97c4b7af5e645b03b5aac00f75f341b5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 471672994
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45740641
      sha256: "b5f494f1943a87de88569de5427e8bc3d9168dedb3738b501220d1632e063989"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -18.043751, -66.732391, -11.870405]
---

# Biomasa Subterránea (tBGB/900m) en el Departamento de La Paz

El mapa muestra la distribución de biomasa subterránea en el departamento de La Paz, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ecosistemas, la captura de carbono y la planificación de acciones de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 526100
- **Extensión WGS84:** `[-69.644931, -18.043751, -66.732391, -11.870405]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_6c09204ffd12`).
[^metadata]: Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_iwq5h/datapackage.json`).
