---
type: "Dataset"
title: "Población bubalina"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/metadata.json"
    title: "Metadatos de geonode:pob_bubalinos_2e232c33 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población bubalina"
    alt_label:
      - "geonode:pob_bubalinos_2e232c33"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1435742
      sha256: "72a2fc5ffb9ffa98c00ba43e4daa1095387df436c379509df400aa258a98c900"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3528334
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 170575
      sha256: "4c5d3d8bf111c6f9f44641e7929dc9a36606563006656a661be4965fcb03d469"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.566334, -22.054768, -57.454849, -10.381229]
---

# Población bubalina

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_bubalinos_2e232c33`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-67.566334, -22.054768, -57.454849, -10.381229]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bubalinos_2e232c33`).
[^metadata]: Metadatos de geonode:pob_bubalinos_2e232c33 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bubalinos_2e232c33/datapackage.json`).
