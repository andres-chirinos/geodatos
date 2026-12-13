---
type: "Dataset"
title: "Mapa de áreas protegidas municipales en Bolivia_ 2002"
description: "Este mapa muestra la distribución geográfica de las diferentes áreas protegidas municipales que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/metadata.json"
    title: "Metadatos de geonode:aps_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas municipales en Bolivia_ 2002"
    alt_label:
      - "geonode:aps_municipales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128558
      sha256: "b04d25fcfb3b909303b3f8317bfa79d25637ee3be7acbdaaabf7864c78f2e226"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 259584
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31585
      sha256: "ea34ab1ebdfa4126aefe441199447b182ecfb252fc6f7a1f89493e7e383056b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.783125, -20.455687, -59.740255, -13.278437]
---

# Mapa de áreas protegidas municipales en Bolivia_ 2002

Este mapa muestra la distribución geográfica de las diferentes áreas protegidas municipales que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:aps_municipales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.783125, -20.455687, -59.740255, -13.278437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_municipales`).
[^metadata]: Metadatos de geonode:aps_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_municipales/datapackage.json`).
