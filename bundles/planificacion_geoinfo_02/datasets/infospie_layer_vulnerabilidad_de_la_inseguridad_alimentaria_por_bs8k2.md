---
type: "Dataset"
title: "Vulnerabilidad de la inseguridad alimentaria por categoría - Indicadores de Contexto Comunitario (ICCOM)"
description: "La vulnerabilidad de la inseguridad alimentaria por categoría se refiere a la susceptibilidad diferenciada de distintos grupos o categorías de población frente a la inseguridad alimentaria, en función de variables específicas como la edad, género, nivel socioeconómico, ubicación geográfica, entre o…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_de_la_inseguridad_alimentaria_por__bs8k2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad de la inseguridad alimentaria por categoría - Indicadores de Contexto Comunitario (ICCOM)"
    alt_label:
      - "infospie:layer_vulnerabilidad_de_la_inseguridad_alimentaria_por__bs8k2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2104562
      sha256: "65c968a971bdd93907de1052fb7b1263f0c5bbe4c81c738f26b0d925c55996e2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11321938
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 380588
      sha256: "5df5b6f3eb51ee1f30d92a85bff965e6e694ed694b2735ddad26d0d26ea6f4e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Vulnerabilidad de la inseguridad alimentaria por categoría - Indicadores de Contexto Comunitario (ICCOM)

La vulnerabilidad de la inseguridad alimentaria por categoría se refiere a la susceptibilidad diferenciada de distintos grupos o categorías de población frente a la inseguridad alimentaria, en función de variables específicas como la edad, género, nivel socioeconómico, ubicación geográfica, entre otros. Este concepto, en el contexto de los Indicadores de Contexto Comunitario (ICCOM).

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_de_la_inseguridad_alimentaria_por__bs8k2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22393
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_de_la_inseguridad_a_ef47e98cdf11`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_de_la_inseguridad_alimentaria_por__bs8k2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_de_la_inseguridad_alimentaria_por_bs8k2/datapackage.json`).
