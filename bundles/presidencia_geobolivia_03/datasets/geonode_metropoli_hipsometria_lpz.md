---
type: "Dataset"
title: "Mapa Hipsométrico de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "En la Región Metropolitana del Departamento de La Paz se presenta un gradiente altitudinal diverso, que contempla una altura mínima de 416 m.s.n.m en el sector norte de Zongo, hasta llegar a los 6.394 m.s.n.m como altura máxima en el sector de la Cordillera Real. Este factor es un aspecto que influ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_hipsometria_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Hipsométrico de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_hipsometria_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 384308
      sha256: "c6a3a9c92391869db8d13b10899a06a5ce2e0a08dc7eb773fc77d6384ed2f15f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1274869
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 295526
      sha256: "a133c1d7bc9336306b9dee084ee0e622ff3b9f956e7fbd3cdc08ab95c0ab45c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728584, -16.917201, -67.619648, -15.496623]
---

# Mapa Hipsométrico de la Región Metropolitana del Departamento de La Paz, Bolivia 2017

En la Región Metropolitana del Departamento de La Paz se presenta un gradiente altitudinal diverso, que contempla una altura mínima de 416 m.s.n.m en el sector norte de Zongo, hasta llegar a los 6.394 m.s.n.m como altura máxima en el sector de la Cordillera Real. Este factor es un aspecto que influye directamente en la producción agrícola, al existir una dependencia directa entre altura y temperatura de un determinado lugar.  Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_hipsometria_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 843
- **Extensión WGS84:** `[-68.728584, -16.917201, -67.619648, -15.496623]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_hipsometria_lpz`).
[^metadata]: Metadatos de geonode:metropoli_hipsometria_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_hipsometria_lpz/datapackage.json`).
