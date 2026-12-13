---
type: "Dataset"
title: "Biomasa Subterránea (tBGB/900m) en el Departamento de Beni"
description: "El mapa muestra la distribución de biomasa subterránea en el departamento de Beni, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ecos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Subterránea (tBGB/900m) en el Departamento de Beni"
    alt_label:
      - "infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69686252
      sha256: "667d70569829708e7c0866bdd77f5fa90113e86c17d5bd84f6175402c7a73d96"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 872290603
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86710899
      sha256: "f4d9dcc87553faaaf2f421bc3b8d55ea4e988fe9581e92058f32960dc149ba11"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.562182, -16.491651, -61.515744, -10.38149]
---

# Biomasa Subterránea (tBGB/900m) en el Departamento de Beni

El mapa muestra la distribución de biomasa subterránea en el departamento de Beni, expresada en toneladas de biomasa subterránea por píxel de 900 m² (tBGB/900m), representando el carbono almacenado en raíces y otros componentes subterráneos de la vegetación, como insumo para la conservación de ecosistemas, la captura de carbono y la planificación de acciones de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 913868
- **Extensión WGS84:** `[-67.562182, -16.491651, -61.515744, -10.38149]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_subterranea_tbgb900m_en_el_d9eed9cc0697`).
[^metadata]: Metadatos de infospie:layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_subterranea_tbgb900m_en_el_departamento_d_13y88/datapackage.json`).
