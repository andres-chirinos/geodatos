---
type: "Dataset"
title: "transmision_sin_20250131"
description: "Capa vectorial geonode:transmision_sin_20250131 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20250131 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "transmision_sin_20250131"
    alt_label:
      - "geonode:transmision_sin_20250131"
      - "geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386565
      sha256: "d91467da977bf607761cad42d0b9479956f89f4a80c79238b1fa4b0e86bd086d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 979988
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 116858
      sha256: "433f68dccbba7e4b0e7707e14ef8620eab090f562e1df1b606b397f74aafcc1c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.714312, -62.518619, -14.340621]
---

# transmision_sin_20250131

Capa vectorial geonode:transmision_sin_20250131 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20250131`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-69.034084, -22.714312, -62.518619, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20250131`).
[^metadata]: Metadatos de geonode:transmision_sin_20250131 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20250131/datapackage.json`).
