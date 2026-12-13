---
type: "Dataset"
title: "Estaciones de gas en Bolivia (2002)"
description: "Información geoespacial de la distribución de estaciones de gas en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al gr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/metadata.json"
    title: "Metadatos de geonode:estaciondegas_149ca838 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de gas en Bolivia (2002)"
    alt_label:
      - "geonode:estaciondegas_149ca838"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2291
      sha256: "5c1ae5775feb1f560cf0ad176e0418ae521f59ca792a607bfa6ea4280fb8bb44"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2343
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18287
      sha256: "703f3622ebf72d8f56b19622d341f5ee33b5c880dbb0c68cc64b23cf05e59dff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.156418, -21.274244, -63.436145, -17.54232]
---

# Estaciones de gas en Bolivia (2002)

Información geoespacial de la distribución de estaciones de gas en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:estaciondegas_149ca838`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-67.156418, -21.274244, -63.436145, -17.54232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciondegas_149ca838`).
[^metadata]: Metadatos de geonode:estaciondegas_149ca838 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciondegas_149ca838/datapackage.json`).
