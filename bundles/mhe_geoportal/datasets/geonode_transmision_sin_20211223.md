---
type: "Dataset"
title: "transmision_sin_20211223"
description: "Capa vectorial geonode:transmision_sin_20211223 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20211223 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "transmision_sin_20211223"
    alt_label:
      - "geonode:transmision_sin_20211223"
      - "geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 355233
      sha256: "29763a9a09320e17f7dcef2bc412f5db137eeccc231031f797cc25080ace9a0a"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 885339
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108460
      sha256: "feb4f1477ea1721e8151bf62716ed529b04df505a752a58b329ee746e92940af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.518619, -13.74719]
---

# transmision_sin_20211223

Capa vectorial geonode:transmision_sin_20211223 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20211223`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 274
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20211223`).
[^metadata]: Metadatos de geonode:transmision_sin_20211223 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20211223/datapackage.json`).
