---
type: "Dataset"
title: "Cuencas de accesibilidad de la ciudad de La Paz_ 2010"
description: "Este mapa representa cuencas de accesibilidad determinadas en base a las barreras físicas, la red vial, servicios, y accesibilidad. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Inve…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/metadata.json"
    title: "Metadatos de geonode:cuencafinal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas de accesibilidad de la ciudad de La Paz_ 2010"
    alt_label:
      - "geonode:cuencafinal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28059
      sha256: "678a7d9c8ea1d69405f03b3a0a8abc3a49bca96dffde78e0a468f706ce93a642"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51570
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43670
      sha256: "efaaac8f4d0eaa6cca11e3bb8b3b4e08d34ccbf6f2195139f71ed769dad74243"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171517, -16.608989, -68.019371, -16.432259]
---

# Cuencas de accesibilidad de la ciudad de La Paz_ 2010

Este mapa representa cuencas de accesibilidad determinadas en base a las barreras físicas, la red vial, servicios, y accesibilidad. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:cuencafinal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.171517, -16.608989, -68.019371, -16.432259]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencafinal`).
[^metadata]: Metadatos de geonode:cuencafinal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencafinal/datapackage.json`).
