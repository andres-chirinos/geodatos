---
type: "Dataset"
title: "Biomasa Subterránea (tBGB/900m) en el Departamento de Tarija"
description: "El mapa muestra la distribución de biomasa subterránea en el departamento de Tarija, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ec…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Subterránea (tBGB/900m) en el Departamento de Tarija"
    alt_label:
      - "infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26263490
      sha256: "bb15efe0fd0073052835e54a6c822faae2eb2b7420a8c463814befec6069d42a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92106175
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21734218
      sha256: "3024b47e1049c26cc0fa95716a27550b2111c1a382e566cab9fa04762e9f9acb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.419912, -22.882827, -62.260919, -20.886984]
---

# Biomasa Subterránea (tBGB/900m) en el Departamento de Tarija

El mapa muestra la distribución de biomasa subterránea en el departamento de Tarija, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ecosistemas, la captura de carbono y la planificación de acciones de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 73
- **Extensión WGS84:** `[-65.419912, -22.882827, -62.260919, -20.886984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_3213062f455f`).
[^metadata]: Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_4m5fv/datapackage.json`).
