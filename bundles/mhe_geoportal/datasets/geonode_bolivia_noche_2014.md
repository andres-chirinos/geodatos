---
type: "Dataset"
title: "Bolivia_Noche_2014"
description: "Capa vectorial geonode:Bolivia_Noche_2014 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/metadata.json"
    title: "Metadatos de geonode:Bolivia_Noche_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bolivia_Noche_2014"
    alt_label:
      - "geonode:Bolivia_Noche_2014"
      - "geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 114338
      sha256: "7eae38ba986f4ac281204bbbc8d946dc1d2676d11a47ab46124f326108f32bae"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 404318
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70189
      sha256: "38bf9cbc352423253504c2ae0e62787c963e28e880e74a18b8e8e1cf5d683eb4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.455244, -22.807501, -57.691165, -9.781598]
---

# Bolivia_Noche_2014

Capa vectorial geonode:Bolivia_Noche_2014 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Bolivia_Noche_2014`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1129
- **Extensión WGS84:** `[-69.455244, -22.807501, -57.691165, -9.781598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2014`).
[^metadata]: Metadatos de geonode:Bolivia_Noche_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2014/datapackage.json`).
