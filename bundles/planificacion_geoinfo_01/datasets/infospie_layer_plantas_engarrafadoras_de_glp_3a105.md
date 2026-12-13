---
type: "Dataset"
title: "Plantas Engarrafadoras de GLP"
description: "El mapa muestra la ubicación de las plantas engarrafadoras de GLP distribuidas en todo el territorio nacional, de acuerdo con información de YPFB. La información presentada permite identificar la cobertura territorial y apoyar la planificación logística para garantizar el abastecimiento energético…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/metadata.json"
    title: "Metadatos de infospie:layer_plantas_engarrafadoras_de_glp_3a105 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas Engarrafadoras de GLP"
    alt_label:
      - "infospie:layer_plantas_engarrafadoras_de_glp_3a105"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6347
      sha256: "740061d6e80820f793fd2c536edccf059eff0b3f4c55aee4ae523b0ad5e2f727"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11447
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22576
      sha256: "0c9fd71192ac063f407038e3cf7e4338fef88ebb17b0eafea7354cb5548f429e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75532, -22.727698, -57.792467, -10.808324]
---

# Plantas Engarrafadoras de GLP

El mapa muestra la ubicación de las plantas engarrafadoras de GLP distribuidas en todo el territorio nacional, de acuerdo con información de YPFB. La información presentada permite identificar la cobertura territorial y apoyar la planificación logística para garantizar el abastecimiento energético a la población.

## Ficha técnica

- **Capa original:** `infospie:layer_plantas_engarrafadoras_de_glp_3a105`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.75532, -22.727698, -57.792467, -10.808324]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_engarrafadoras_de_glp_3a105`).
[^metadata]: Metadatos de infospie:layer_plantas_engarrafadoras_de_glp_3a105 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_engarrafadoras_de_glp_3a105/datapackage.json`).
