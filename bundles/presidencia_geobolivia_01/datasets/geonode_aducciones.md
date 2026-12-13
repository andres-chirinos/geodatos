---
type: "Dataset"
title: "Sistemas de aducción de las ciudades de La Paz y El Alto_ 2011"
description: "El mapa muestra el sistema de tuberías y canales de la empresa EPSAS, que provee de agua a la metrópoli paceña. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aducciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aducciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/metadata.json"
    title: "Metadatos de geonode:aducciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas de aducción de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:aducciones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aducciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aducciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17568
      sha256: "21e456aa5afcade300403c6250eb8e73580eaab2068874e6d53def64742a584a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aducciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28586
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aducciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30771
      sha256: "54062bee894485459e852d19827094bd8a5721694851f76162053310909c088b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.303943, -16.496167, -68.021015, -16.225287]
---

# Sistemas de aducción de las ciudades de La Paz y El Alto_ 2011

El mapa muestra el sistema de tuberías y canales de la empresa EPSAS, que provee de agua a la metrópoli paceña. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:aducciones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aducciones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aducciones)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.303943, -16.496167, -68.021015, -16.225287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aducciones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aducciones`).
[^metadata]: Metadatos de geonode:aducciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aducciones/datapackage.json`).
