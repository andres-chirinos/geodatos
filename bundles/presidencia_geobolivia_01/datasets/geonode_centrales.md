---
type: "Dataset"
title: "Centrales electricas de las ciudades de La Paz y El Alto_ 2010"
description: "Este mapa representa la distribución espacial de la generación de energía eléctrica en las ciudades de La Paz y El Alto, plantas de producción de electricidad en el área norte de La Paz como COBEE, HB, Zongo, y Taquesi. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulne…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centrales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/metadata.json"
    title: "Metadatos de geonode:centrales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales electricas de las ciudades de La Paz y El Alto_ 2010"
    alt_label:
      - "geonode:centrales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centrales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5110
      sha256: "976d9e2e9e7d6913803d4517d6b828ddbd3db2b0972eb4fd8b34988fd18c3a66"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5985
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22045
      sha256: "016e96af5c4b53378d257011ced31cc170d26fec127740fae21434da8d66826c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.179924, -16.562396, -67.738192, -16.041576]
---

# Centrales electricas de las ciudades de La Paz y El Alto_ 2010

Este mapa representa la distribución espacial de la generación de energía eléctrica en las ciudades de La Paz y El Alto, plantas de producción de electricidad en el área norte de La Paz como COBEE, HB, Zongo, y Taquesi. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:centrales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centrales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.179924, -16.562396, -67.738192, -16.041576]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centrales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrales`).
[^metadata]: Metadatos de geonode:centrales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrales/datapackage.json`).
