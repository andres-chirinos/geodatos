---
type: "Dataset"
title: "Mapa de botaderos a cielo abierto sobre áreas con amenaza de inundación en Bolivia_ 2012"
description: "El presente mapa muestra la ubicación de los botaderos a cielo abierto de los municipios analizados, ubicados sobre áreas con amenaza de inundación, que corresponden a fosas excavadas o depresiones naturales, donde se depositan los residuos sin ninguna medida de prevención y control de contaminació…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_botadero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_botadero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/metadata.json"
    title: "Metadatos de geonode:botadero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de botaderos a cielo abierto sobre áreas con amenaza de inundación en Bolivia_ 2012"
    alt_label:
      - "geonode:botadero"
      - "geodatosbolivia_presidencia_geobolivia_geonode_botadero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_botadero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21823
      sha256: "0884695e48f76da7aa53d4a2e5452d727aab453c6e7bf73bef776baa9561a09f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_botadero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 105449
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_botadero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38772
      sha256: "fc838659e57a2017a76bb3cbf62eb3ca1f9cd1cd1565f07b651b02106933100b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.556418, -22.711514, -57.754487, -10.791085]
---

# Mapa de botaderos a cielo abierto sobre áreas con amenaza de inundación en Bolivia_ 2012

El presente mapa muestra la ubicación de los botaderos a cielo abierto de los municipios analizados, ubicados sobre áreas con amenaza de inundación, que corresponden a fosas excavadas o depresiones naturales, donde se depositan los residuos sin ninguna medida de prevención y control de contaminación y por lo general se realiza la quema con cierta frecuencia se calcula que el 30 % de estos están próximos a orillas de ríos, el 5% cerca a cultivos y el 25% a una distancia menor a 1 km del centro poblado. Elaborado por la Dirección General de Gestión Integral de Residuos Solidos (DGGIRS) del Ministerio de Medio Ambiente y Agua en el año 2012 a escala 1:6500000.

## Ficha técnica

- **Capa original:** `geonode:botadero`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_botadero`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_botadero)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 168
- **Extensión WGS84:** `[-69.556418, -22.711514, -57.754487, -10.791085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_botadero) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_botadero`).
[^metadata]: Metadatos de geonode:botadero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_botadero/datapackage.json`).
