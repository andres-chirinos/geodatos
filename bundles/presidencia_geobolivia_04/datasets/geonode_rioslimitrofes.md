---
type: "Dataset"
title: "Mapa de rios limitrofes de Bolivia, 2002"
description: "El presente mapa da a conocer los ríos limítrofes de Bolivia, mostrando su origen y su paso del mismo, en algunos casos estos ríos son límites entre departamentos, ciudades, localidades de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/metadata.json"
    title: "Metadatos de geonode:rioslimitrofes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de rios limitrofes de Bolivia, 2002"
    alt_label:
      - "geonode:rioslimitrofes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2775328
      sha256: "8e3c1b5b6e7a1a85627f8c135c4eccc12a5b630af896c305fce83426a4559bd4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5578503
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 343131
      sha256: "b818e98c6ede9e537e57415ec8cf910266af2618e2da795f2bb7b256033cacde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572585, -22.90803, -57.221811, -9.65461]
---

# Mapa de rios limitrofes de Bolivia, 2002

El presente mapa da a conocer los ríos limítrofes de Bolivia, mostrando su origen y su paso del mismo, en algunos casos estos ríos son límites entre departamentos, ciudades, localidades de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rioslimitrofes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 940
- **Extensión WGS84:** `[-69.572585, -22.90803, -57.221811, -9.65461]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rioslimitrofes`).
[^metadata]: Metadatos de geonode:rioslimitrofes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rioslimitrofes/datapackage.json`).
