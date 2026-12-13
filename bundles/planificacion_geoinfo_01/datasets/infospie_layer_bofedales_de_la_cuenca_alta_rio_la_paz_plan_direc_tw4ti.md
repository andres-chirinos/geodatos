---
type: "Dataset"
title: "Bofedales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa muestra las superficies para ecosistemas de altura tipo bofedal en el marco del Plan Director de la Cuenca Alta del Río La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/metadata.json"
    title: "Metadatos de infospie:layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bofedales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 718030
      sha256: "e4d139b3eaac642464a1faaa89bf371ba6007e8ecc3521e358efe8b34db333c6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1631874
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117090
      sha256: "f6e1ff2509c09dea3c9e17d333531080a34d7027ec3916615f2377655315a14f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.154534, -16.811628, -67.700663, -16.310556]
---

# Bofedales de la Cuenca Alta Rio La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa muestra las superficies para ecosistemas de altura tipo bofedal en el marco del Plan Director de la Cuenca Alta del Río La Paz.

## Ficha técnica

- **Capa original:** `infospie:layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 394
- **Extensión WGS84:** `[-68.154534, -16.811628, -67.700663, -16.310556]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_bofedales_de_la_cuenca_alta_rio_la_5d819d4d2ab9`).
[^metadata]: Metadatos de infospie:layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_bofedales_de_la_cuenca_alta_rio_la_paz_plan_direc_tw4ti/datapackage.json`).
