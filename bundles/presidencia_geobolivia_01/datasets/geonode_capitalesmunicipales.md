---
type: "Dataset"
title: "Mapa de capitales municipales de Bolivia"
description: "El mapa nos muestra información sobre las capitales de los municipios de cada departamento de Bolivia, que nos muestra los centros administrativos de cada municipio del país. realizado por el Instituto Nacional de Estadística INE, y publicado por la Universidad de Texas."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/metadata.json"
    title: "Metadatos de geonode:capitalesmunicipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de capitales municipales de Bolivia"
    alt_label:
      - "geonode:capitalesmunicipales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35643
      sha256: "a6845683522584fe309b1f95e3445fbaac3c9825d931c926300d637ab7dd8ec0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 170652
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61801
      sha256: "4eb7df5ed505a13660acf43b1f53a8404e91f27de091ed049699c95d2cdc01f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# Mapa de capitales municipales de Bolivia

El mapa nos muestra información sobre las capitales de los municipios de cada departamento de Bolivia, que nos muestra los centros administrativos de cada municipio del país. realizado por el Instituto Nacional de Estadística INE, y publicado por la Universidad de Texas.

## Ficha técnica

- **Capa original:** `geonode:capitalesmunicipales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitalesmunicipales`).
[^metadata]: Metadatos de geonode:capitalesmunicipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitalesmunicipales/datapackage.json`).
