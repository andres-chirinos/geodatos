---
type: "Dataset"
title: "Mapa de gasoductos en Bolivia, 2002"
description: "Este mapa presenta información del Gasoducto en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gasolina"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gasolina)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/metadata.json"
    title: "Metadatos de geonode:gasolina en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de gasoductos en Bolivia, 2002"
    alt_label:
      - "geonode:gasolina"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gasolina"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gasolina/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 73796
      sha256: "6a906a38ad16c764d17c4e9578305593ecf74aba92dceac318ddcb71fa781d7f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gasolina/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 144648
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gasolina/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27546
      sha256: "fda1e4a5235e70143d3b2be7b936ea78dcf457bf643d22c9409507ff7f2e98e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199337, -22.001187, -57.823761, -14.840016]
---

# Mapa de gasoductos en Bolivia, 2002

Este mapa presenta información del Gasoducto en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:gasolina`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gasolina`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gasolina)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.199337, -22.001187, -57.823761, -14.840016]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gasolina) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gasolina`).
[^metadata]: Metadatos de geonode:gasolina en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gasolina/datapackage.json`).
