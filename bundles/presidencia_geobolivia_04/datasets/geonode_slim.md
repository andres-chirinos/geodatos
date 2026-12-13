---
type: "Dataset"
title: "Ubicación de Servicios Legales Integrales Municipales, 2015"
description: "El mapa presenta información acerca las direcciones, teléfonos y datos de los principales Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia. Elaborado por La Alianza Libres Sin Violencia una iniciativa interi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_slim"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_slim)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/metadata.json"
    title: "Metadatos de geonode:slim en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Servicios Legales Integrales Municipales, 2015"
    alt_label:
      - "geonode:slim"
      - "geodatosbolivia_presidencia_geobolivia_geonode_slim"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_slim/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22904
      sha256: "c1247d9b315a7e5c8bfd3c718dc736e769039cc0423e54f0daac308f64f1f5a8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_slim/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114190
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_slim/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29010
      sha256: "69f208b3973fe3dae454a7e4f053c63c265d7c0c0097c95df08db791073e78b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2523, -22.7323, -58.4053, -10.92776]
---

# Ubicación de Servicios Legales Integrales Municipales, 2015

El mapa presenta información acerca las direcciones, teléfonos y datos de los principales Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia. Elaborado por La Alianza Libres Sin Violencia una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que llevan décadas luchando por los derechos de las mujeres bolivianas, con datos actualizados a septiembre de 2015.

## Ficha técnica

- **Capa original:** `geonode:slim`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_slim`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_slim)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 246
- **Extensión WGS84:** `[-69.2523, -22.7323, -58.4053, -10.92776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_slim) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_slim`).
[^metadata]: Metadatos de geonode:slim en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_slim/datapackage.json`).
