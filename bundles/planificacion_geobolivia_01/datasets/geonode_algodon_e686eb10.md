---
type: "Dataset"
title: "Algodon"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/metadata.json"
    title: "Metadatos de geonode:algodon_e686eb10 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Algodon"
    alt_label:
      - "geonode:algodon_e686eb10"
      - "geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 173295
      sha256: "ade93dd3c05ff918f3e5f51ce56366e81ed155eedfaee24e5e9e976b1dac7fc0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 456054
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66320
      sha256: "d324bd10fc27559c4dc57ca1fed0f0a8e297810023c1ed5ab5def60af39b9bbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.700878, -18.93645, -61.129483, -16.416398]
---

# Algodon

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:algodon_e686eb10`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-63.700878, -18.93645, -61.129483, -16.416398]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_algodon_e686eb10`).
[^metadata]: Metadatos de geonode:algodon_e686eb10 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_algodon_e686eb10/datapackage.json`).
