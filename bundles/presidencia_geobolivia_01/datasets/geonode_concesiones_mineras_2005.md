---
type: "Dataset"
title: "Mapa de concesiones mineras de Bolivia_ 2005"
description: "Este mapa presenta la propiedad minera de pertenencia del Estado, otorgada en concesiones a personas individuales o colectivas. Representada a través de una o varias cuadriculas colindantes cuyos vértices superficiales están determinados mediante coordenadas UTM, referidas al Sistema Geodésico Mund…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/metadata.json"
    title: "Metadatos de geonode:concesiones_mineras_2005 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de concesiones mineras de Bolivia_ 2005"
    alt_label:
      - "geonode:concesiones_mineras_2005"
      - "geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2199017
      sha256: "178a1b14865b2a4ba47eeaeaf95373c501954abfc0f9881c4ec9f37e81d42d6a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12941405
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 587055
      sha256: "0a4252b2ef5b005f31e55d927fbfdb82c5f2617d5df010ee5bfb1a8c90ecea8f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.548295, -22.879537, -57.463451, -9.775451]
---

# Mapa de concesiones mineras de Bolivia_ 2005

Este mapa presenta la propiedad minera de pertenencia del Estado, otorgada en concesiones a personas individuales o colectivas. Representada a través de una o varias cuadriculas colindantes cuyos vértices superficiales están determinados mediante coordenadas UTM, referidas al Sistema Geodésico Mundial (WGS-84), cuyas medidas se orientan de norte a sur y se registran en el Cuadriculado Minero Nacional. Elaborado en 2005 por el Sistema Nacional de Información para el Desarrollo (SNID).

## Ficha técnica

- **Capa original:** `geonode:concesiones_mineras_2005`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10332
- **Extensión WGS84:** `[-69.548295, -22.879537, -57.463451, -9.775451]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_mineras_2005`).
[^metadata]: Metadatos de geonode:concesiones_mineras_2005 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_mineras_2005/datapackage.json`).
