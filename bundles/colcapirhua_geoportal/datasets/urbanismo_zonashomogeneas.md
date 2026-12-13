---
type: "Dataset"
title: "zonasHomogeneas"
description: "Zonas Homogeneas del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/metadata.json"
    title: "Metadatos de Urbanismo:zonasHomogeneas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonasHomogeneas"
    alt_label:
      - "Urbanismo:zonasHomogeneas"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 985856
      sha256: "59249b2f9ed32d7f40e3796ef5c2ecf6257098b95ec2cff92e0dd12892483728"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2090352
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256069, -17.42865, -66.207353, -17.350056]
---

# zonasHomogeneas

Zonas Homogeneas del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Urbanismo:zonasHomogeneas`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-66.256069, -17.42865, -66.207353, -17.350056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonashomogeneas`).
[^metadata]: Metadatos de Urbanismo:zonasHomogeneas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonashomogeneas/datapackage.json`).
