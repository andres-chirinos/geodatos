---
type: "Dataset"
title: "Proyectos Cofinanciados Gestión 2017 FONADIN_ Bolivia"
description: "Esta cobertura geográfica muestra la localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas represen…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/metadata.json"
    title: "Metadatos de geonode:proyecto_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados Gestión 2017 FONADIN_ Bolivia"
    alt_label:
      - "geonode:proyecto_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15361
      sha256: "55083d0c9b1abe44ebd8a283934288877ffdf8630fabf9896bc243a9d98f9068"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50214
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35134
      sha256: "0d8ce126a1634570120b1bd67b04063589a33916760f2a464af890b49f1898c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.754893, -18.769541, -64.230844, -15.581341]
---

# Proyectos Cofinanciados Gestión 2017 FONADIN_ Bolivia

Esta cobertura geográfica muestra la localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas representativa o con mas beneficiarios. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `geonode:proyecto_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-67.754893, -18.769541, -64.230844, -15.581341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_2017`).
[^metadata]: Metadatos de geonode:proyecto_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_2017/datapackage.json`).
