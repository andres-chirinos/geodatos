---
type: "Dataset"
title: "Canalizacion de ríos en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa muestra la distribución y localización de las canalizaciones de los ríos de las ciudades de La Paz y El Alto, y así poder realizar estudios hidrológicos, así como para el diseño de obras de ingeniería, a fin de elaborar los proyectos de adecuación y protección para los demás afluentes. El…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/metadata.json"
    title: "Metadatos de geonode:canalizaciones_lp_ea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Canalizacion de ríos en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:canalizaciones_lp_ea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 263455
      sha256: "cb6b8bfffcb28957c5964bf71b5f32f435ea56ba30e2c201a8a5e6a780138649"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 594079
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85168
      sha256: "e0bcf1ddaa410c0d42d0f1fb7fef29bf571577c82eba8594d39a1e0f9ffcfe4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.265694, -16.560691, -68.035099, -16.450321]
---

# Canalizacion de ríos en las ciudades de La Paz y El Alto_ 2011

Este mapa muestra la distribución y localización de las canalizaciones de los ríos de las ciudades de La Paz y El Alto, y así poder realizar estudios hidrológicos, así como para el diseño de obras de ingeniería, a fin de elaborar los proyectos de adecuación y protección para los demás afluentes. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:canalizaciones_lp_ea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-68.265694, -16.560691, -68.035099, -16.450321]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_canalizaciones_lp_ea`).
[^metadata]: Metadatos de geonode:canalizaciones_lp_ea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_canalizaciones_lp_ea/datapackage.json`).
