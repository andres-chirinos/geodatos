---
type: "Dataset"
title: "Biomasa Subterránea (tBGB/900m) en el Departamento de Pando"
description: "El mapa muestra la distribución de biomasa subterránea en el departamento de Pando, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de eco…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Subterránea (tBGB/900m) en el Departamento de Pando"
    alt_label:
      - "infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 140810031
      sha256: "da83fb7a405be912771d3493b7cb9090b20befb095084a672c5a687672b622c3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 399710502
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63926569
      sha256: "89b40037cbd816d4c10c925074ba24eb65db591d096f11cd85c469ef7ac59136"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -12.49844, -65.28681, -9.669633]
---

# Biomasa Subterránea (tBGB/900m) en el Departamento de Pando

El mapa muestra la distribución de biomasa subterránea en el departamento de Pando, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ecosistemas, la captura de carbono y la planificación de acciones de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-69.574748, -12.49844, -65.28681, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_2476d6d94311`).
[^metadata]: Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_poo4gg/datapackage.json`).
