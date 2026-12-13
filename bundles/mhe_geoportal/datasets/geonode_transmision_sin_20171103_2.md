---
type: "Dataset"
title: "transmision_sin_20171103_2"
description: "Capa vectorial geonode:transmision_sin_20171103_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20171103_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "transmision_sin_20171103_2"
    alt_label:
      - "geonode:transmision_sin_20171103_2"
      - "geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 292780
      sha256: "f959e1f6cb47256f63daa57b04d213915c643e3a410017e1df0ac084a7ad8b27"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 733397
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87824
      sha256: "3a0edc3f8595985b8369e6afb2f76ecbd39511c0081a0c733b5a5f39042af61a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.715982, -14.340621]
---

# transmision_sin_20171103_2

Capa vectorial geonode:transmision_sin_20171103_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20171103_2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 236
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.715982, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20171103_2`).
[^metadata]: Metadatos de geonode:transmision_sin_20171103_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20171103_2/datapackage.json`).
