---
type: "Dataset"
title: "Red vial fundamental de Bolivia_ 2016"
description: "Dato de las carreteras que conforman la RVF (Red Vial Fundamental), lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/metadata.json"
    title: "Metadatos de geonode:redvialfundamental_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red vial fundamental de Bolivia_ 2016"
    alt_label:
      - "geonode:redvialfundamental_2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5845038
      sha256: "504ad700d303e8cc9e61d5661ccd52488e32ae6daa2fe1b0c623cef70210798a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11381923
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 373639
      sha256: "6a32b817c9ebd0565aeb854b291169c3e39fc3d13e0139001eda9957770aa841"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.735425, -57.707988, -10.808227]
---

# Red vial fundamental de Bolivia_ 2016

Dato de las carreteras que conforman la RVF (Red Vial Fundamental), lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134, los cuales no se los toma en cuenta. Una carretera o ruta es una vía de dominio y uso público, proyectada y construida fundamentalmente para la circulación de vehículos automóviles. Las carreteras se distinguen de un simple camino porque están especialmente concebidas para la circulación de vehículos de transporte.

## Ficha técnica

- **Capa original:** `geonode:redvialfundamental_2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-69.594858, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redvialfundamental_2016`).
[^metadata]: Metadatos de geonode:redvialfundamental_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redvialfundamental_2016/datapackage.json`).
