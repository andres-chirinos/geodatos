---
type: "Dataset"
title: "Cuencas de accesibilidad de la ciudad de La Paz (2010)"
description: "Información geoespacial de las cuencas de accesibilidad determinadas en base a las barreras físicas, la red vial, servicios, y accesibilidad. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Institu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/metadata.json"
    title: "Metadatos de geonode:cuencafinal_b7f11945 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas de accesibilidad de la ciudad de La Paz (2010)"
    alt_label:
      - "geonode:cuencafinal_b7f11945"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23963
      sha256: "d84ef4c2746c44ebcc01437feff2bc72bc4e05a6ac1a2b32a5397593115201bf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51939
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43670
      sha256: "efaaac8f4d0eaa6cca11e3bb8b3b4e08d34ccbf6f2195139f71ed769dad74243"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171517, -16.608989, -68.019371, -16.432259]
---

# Cuencas de accesibilidad de la ciudad de La Paz (2010)

Información geoespacial de las cuencas de accesibilidad determinadas en base a las barreras físicas, la red vial, servicios, y accesibilidad. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:cuencafinal_b7f11945`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.171517, -16.608989, -68.019371, -16.432259]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencafinal_b7f11945`).
[^metadata]: Metadatos de geonode:cuencafinal_b7f11945 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencafinal_b7f11945/datapackage.json`).
