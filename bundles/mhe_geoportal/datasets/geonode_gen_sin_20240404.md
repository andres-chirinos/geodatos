---
type: "Dataset"
title: "gen_sin_20240404"
description: "Capa vectorial geonode:gen_sin_20240404 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/metadata.json"
    title: "Metadatos de geonode:gen_sin_20240404 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gen_sin_20240404"
    alt_label:
      - "geonode:gen_sin_20240404"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6190
      sha256: "c5832d35cb431f8d935bb359e74ce4f0ee8009b938ba7265e2c1fa9c15a0e903"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15221
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24885
      sha256: "74914d256be5372ab38968fb9bfdd58a4ecbf4f97ddb7b31b1320c801f5bd7a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -62.838045, -14.340558]
---

# gen_sin_20240404

Capa vectorial geonode:gen_sin_20240404 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20240404`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.181144, -21.835192, -62.838045, -14.340558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20240404`).
[^metadata]: Metadatos de geonode:gen_sin_20240404 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20240404/datapackage.json`).
