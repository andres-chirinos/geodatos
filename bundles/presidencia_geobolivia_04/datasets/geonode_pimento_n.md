---
type: "Dataset"
title: "Producción de Pimentón en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, pero ambas se encuentran dentro la zona de los Valles Cerrados. Una de las áreas dentro esta zona se ubica al nor-oeste y la otr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pimento_n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/metadata.json"
    title: "Metadatos de geonode:pimento_n en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Pimentón en el Departamento de La Paz"
    alt_label:
      - "geonode:pimento_n"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pimento_n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 731194
      sha256: "35f645e251fad5576d9c7801dbe1d287521460fda10d7f49e7b274634466fe82"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1536874
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114017
      sha256: "f94e650aafcc4b12268bb8387a80294009cba8591de5e03849678a446f5b675b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.618295, -66.732113, -11.849681]
---

# Producción de Pimentón en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, pero ambas se encuentran dentro la zona de los Valles Cerrados. Una de las áreas dentro esta zona se ubica al nor-oeste y la otra se ubica al sur-este. La mayor producción de este cultivo está distribuida en cuatro municipios (Sorata, Tacacoma, Cairoma y Chuma) que llegan a sumar el 81% de la producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:pimento_n`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pimento_n`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.211963, -17.618295, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pimento_n) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pimento_n`).
[^metadata]: Metadatos de geonode:pimento_n en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pimento_n/datapackage.json`).
