---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia"
description: "Información geoespacial de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/metadata.json"
    title: "Metadatos de geonode:criogrande_hidrografia_6935fed7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia"
    alt_label:
      - "geonode:criogrande_hidrografia_6935fed7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6047687
      sha256: "28a3ffef62a90eb9df5e1dab7b33042b3ddd04ffbac7aeb594bae216be943e18"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14415435
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 617684
      sha256: "06bab089c8887c1766e7e73353e9a99b695c86ce6332f50949e92972619c53c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.7515, -20.03118, -62.539692, -15.94003]
---

# Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia

Información geoespacial de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:criogrande_hidrografia_6935fed7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 425
- **Extensión WGS84:** `[-66.7515, -20.03118, -62.539692, -15.94003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_hidrografia_6935fed7`).
[^metadata]: Metadatos de geonode:criogrande_hidrografia_6935fed7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_hidrografia_6935fed7/datapackage.json`).
