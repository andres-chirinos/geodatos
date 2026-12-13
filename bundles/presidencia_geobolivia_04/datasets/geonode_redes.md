---
type: "Dataset"
title: "Redes de salud de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la ubicación y área de cobertura de las redes de salud en las ciudades de La Paz y El Alto, involucran a actores que brindan servicios de salud a lo largo de los distintos niveles de atención y a las personas u organizaciones que no necesariamente se desempeñan como efectores e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/metadata.json"
    title: "Metadatos de geonode:redes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de salud de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:redes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_redes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19881
      sha256: "95fa8c0335be8e5e0615a088d79635419cd2f85f3e5e178f7220f5cbf1eff2e2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34689
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34425
      sha256: "c7b5a182e0a50207d54a3b665dce61cfda8352e13b6a237ab5f709c590796a09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.281345, -16.595419, -68.04125, -16.452583]
---

# Redes de salud de las ciudades de La Paz y El Alto_ 2011

Este mapa representa la ubicación y área de cobertura de las redes de salud en las ciudades de La Paz y El Alto, involucran a actores que brindan servicios de salud a lo largo de los distintos niveles de atención y a las personas u organizaciones que no necesariamente se desempeñan como efectores en los servicios. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:redes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_redes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.281345, -16.595419, -68.04125, -16.452583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes`).
[^metadata]: Metadatos de geonode:redes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes/datapackage.json`).
