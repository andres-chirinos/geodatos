---
type: "Dataset"
title: "Oleoductos de Bolivia (2002)"
description: "Información geoespacial de las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/metadata.json"
    title: "Metadatos de geonode:oleoductos_04d3e5e7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oleoductos de Bolivia (2002)"
    alt_label:
      - "geonode:oleoductos_04d3e5e7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27472
      sha256: "1e7dfd3647261f19ba92cd5d17aa9ac4d90ba1a9c74ca190564fe532c3768e77"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55497
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32690
      sha256: "6c4f3be5d328c0444162beb3f84d1ca73ce95d1ca169d9f356f3f74534f64443"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.50385, -22.487772, -62.91745, -16.889767]
---

# Oleoductos de Bolivia (2002)

Información geoespacial de las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:oleoductos_04d3e5e7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-69.50385, -22.487772, -62.91745, -16.889767]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oleoductos_04d3e5e7`).
[^metadata]: Metadatos de geonode:oleoductos_04d3e5e7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oleoductos_04d3e5e7/datapackage.json`).
