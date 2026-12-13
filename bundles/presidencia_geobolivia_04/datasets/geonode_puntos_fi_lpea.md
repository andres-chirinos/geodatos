---
type: "Dataset"
title: "Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/metadata.json"
    title: "Metadatos de geonode:puntos_fi_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:puntos_fi_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19474
      sha256: "b92fcdee9403983b9856a53b9b1132b86c560ed89c2e736a612f61ff6f28b2d2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90469
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31980
      sha256: "710dd5943874e437e41393e52dcdbe8565db89b9037d58b143dae7ddc2c1e8fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.25105, -16.619334, -68.029423, -16.443191]
---

# Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:puntos_fi_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 353
- **Extensión WGS84:** `[-68.25105, -16.619334, -68.029423, -16.443191]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_fi_lpea`).
[^metadata]: Metadatos de geonode:puntos_fi_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_fi_lpea/datapackage.json`).
