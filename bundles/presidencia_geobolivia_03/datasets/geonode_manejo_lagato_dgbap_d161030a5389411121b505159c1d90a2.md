---
type: "Dataset"
title: "Distribución Espacial del Lagarto Bolivia, 2020"
description: "Se muestra la distribución espacial del lagarto para su manejo y conservación de esta especie en el territorio boliviano. Información obtenida del Ministerio de Medio Ambiente y Agua a fecha septiembre 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/metadata.json"
    title: "Metadatos de geonode:manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución Espacial del Lagarto Bolivia, 2020"
    alt_label:
      - "geonode:manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 575959
      sha256: "380ee157911d2848ab19e88f39804b04ba294e7f0a31750de85400d09055fe50"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1110854
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46899
      sha256: "c891849d173dbafb90a0a6caf6741eec78e0008e0feb974c58848f2a4a63d77c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.653499, -17.774854, -57.717975, -12.163004]
---

# Distribución Espacial del Lagarto Bolivia, 2020

Se muestra la distribución espacial del lagarto para su manejo y conservación de esta especie en el territorio boliviano. Información obtenida del Ministerio de Medio Ambiente y Agua a fecha septiembre 2020.

## Ficha técnica

- **Capa original:** `geonode:manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.653499, -17.774854, -57.717975, -12.163004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2`).
[^metadata]: Metadatos de geonode:manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manejo_lagato_dgbap_d161030a5389411121b505159c1d90a2/datapackage.json`).
