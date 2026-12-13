---
type: "Dataset"
title: "Mapa del área metropolitana de La Paz"
description: "El Mapa muestra información espacial del Área Metropolitana de La Paz (AMLP) comprendida por las ciudades de La Paz y El Alto que constituye el asentamiento urbano más importante de Bolivia, con una alta concentración de las actividades financieras y económicas. Siendo La Paz está centralizada la m…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/metadata.json"
    title: "Metadatos de geonode:metropoli en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del área metropolitana de La Paz"
    alt_label:
      - "geonode:metropoli"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26367
      sha256: "180bdf37487deaf894f2e3f35b30e67fd233651c39c819b9c0d2de9e2eb0699d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48815
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41008
      sha256: "134c5c5c38e36b674c30fddb99129a191689ca11475993e3f28a609c083bfc20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.38778, -16.69954, -67.950851, -16.436719]
---

# Mapa del área metropolitana de La Paz

El Mapa muestra información espacial del Área Metropolitana de La Paz (AMLP) comprendida por las ciudades de La Paz y El Alto que constituye el asentamiento urbano más importante de Bolivia, con una alta concentración de las actividades financieras y económicas. Siendo La Paz está centralizada la mayoría de la administración pública de Bolivia. Elaborado por el Instituto francés de Investigación para el Desarrollo (IRD).

## Ficha técnica

- **Capa original:** `geonode:metropoli`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.38778, -16.69954, -67.950851, -16.436719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli`).
[^metadata]: Metadatos de geonode:metropoli en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli/datapackage.json`).
