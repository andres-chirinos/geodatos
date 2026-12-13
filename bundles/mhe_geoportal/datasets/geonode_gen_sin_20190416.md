---
type: "Dataset"
title: "gen_sin_20190416"
description: "Capa vectorial geonode:gen_sin_20190416 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/metadata.json"
    title: "Metadatos de geonode:gen_sin_20190416 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gen_sin_20190416"
    alt_label:
      - "geonode:gen_sin_20190416"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6199
      sha256: "4007681b7329c2b292a7d81eb81047f9d20793817248a4f097e74b3dff629a4e"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15332
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25149
      sha256: "5926991eae648294580ce75af291fefb3074a2f2caea30235a5536f7af4c94cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.18338, -21.835192, -63.139838, -13.747522]
---

# gen_sin_20190416

Capa vectorial geonode:gen_sin_20190416 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20190416`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.18338, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20190416`).
[^metadata]: Metadatos de geonode:gen_sin_20190416 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20190416/datapackage.json`).
