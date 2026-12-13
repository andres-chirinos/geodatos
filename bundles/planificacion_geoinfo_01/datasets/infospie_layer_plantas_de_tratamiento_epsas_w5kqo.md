---
type: "Dataset"
title: "Plantas de tratamiento EPSAS"
description: "El mapa presenta la ubicación de las plantas de tratamiento EPSAS en el municipio de Nuestra Señora de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/metadata.json"
    title: "Metadatos de infospie:layer_plantas_de_tratamiento_epsas_w5kqo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de tratamiento EPSAS"
    alt_label:
      - "infospie:layer_plantas_de_tratamiento_epsas_w5kqo"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2346
      sha256: "5398dc0cbd8c8ba1e42e676589d306931c71cd9ebc8bc93f6328c6e2e9d3e383"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1042
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17358
      sha256: "1e45b462e9e9e1543044061c2e26293e24628c617e92da746ecb84f1c08a099d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153291, -16.496429, -68.056247, -16.422639]
---

# Plantas de tratamiento EPSAS

El mapa presenta la ubicación de las plantas de tratamiento EPSAS en el municipio de Nuestra Señora de La Paz.

## Ficha técnica

- **Capa original:** `infospie:layer_plantas_de_tratamiento_epsas_w5kqo`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.153291, -16.496429, -68.056247, -16.422639]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plantas_de_tratamiento_epsas_w5kqo`).
[^metadata]: Metadatos de infospie:layer_plantas_de_tratamiento_epsas_w5kqo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plantas_de_tratamiento_epsas_w5kqo/datapackage.json`).
