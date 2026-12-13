---
type: "Dataset"
title: "Amenaza de incendios forestales cuenca Coroico"
description: "El mapa muestra la amenaza de incendios forestales en la Cuenca Coroico. Los incendios forestales son una amenaza recurrente, especialmente en la temporada seca, y pueden ser provocados por actividades humanas como la agricultura o la expansión de pastizales. Estos incendios no solo destruyen grand…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de incendios forestales cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 468166
      sha256: "3425819bbec506028e3cb789613a11960fef9fc051fccc98fb57e15b98b75f6b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2354662
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 340995
      sha256: "439d211fcea0c68cd94aee6373cffa868d2a482d15752ecade030f83918826dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.53821, -16.413134, -67.227433, -15.102987]
---

# Amenaza de incendios forestales cuenca Coroico

El mapa muestra la amenaza de incendios forestales en la Cuenca Coroico. Los incendios forestales son una amenaza recurrente, especialmente en la temporada seca, y pueden ser provocados por actividades humanas como la agricultura o la expansión de pastizales. Estos incendios no solo destruyen grandes áreas de bosque, sino que también liberan cantidades significativas de carbono a la atmósfera, afectando la calidad del aire y la salud de las personas. La regeneración de los ecosistemas afectados es un proceso lento, lo que prolonga el impacto negativo sobre la biodiversidad y la economía local

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3263
- **Extensión WGS84:** `[-68.53821, -16.413134, -67.227433, -15.102987]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_cu_85dbb06ca1a5`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_cuenca_coroico_1gk0l/datapackage.json`).
