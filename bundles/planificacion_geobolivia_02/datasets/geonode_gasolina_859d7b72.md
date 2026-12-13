---
type: "Dataset"
title: "Gasoductos en Bolivia (2002)"
description: "Información geoespacial del Gasoducto en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/metadata.json"
    title: "Metadatos de geonode:gasolina_859d7b72 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gasoductos en Bolivia (2002)"
    alt_label:
      - "geonode:gasolina_859d7b72"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59231
      sha256: "629a33d8a6caf2c7f86c5ed056025bf7875d5cc694e2d62adfaeef28688a8f52"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 145227
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27546
      sha256: "fda1e4a5235e70143d3b2be7b936ea78dcf457bf643d22c9409507ff7f2e98e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199337, -22.001187, -57.823761, -14.840016]
---

# Gasoductos en Bolivia (2002)

Información geoespacial del Gasoducto en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:gasolina_859d7b72`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.199337, -22.001187, -57.823761, -14.840016]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gasolina_859d7b72`).
[^metadata]: Metadatos de geonode:gasolina_859d7b72 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gasolina_859d7b72/datapackage.json`).
