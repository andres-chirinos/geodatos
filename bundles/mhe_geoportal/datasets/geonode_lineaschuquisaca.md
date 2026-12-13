---
type: "Dataset"
title: "LineasChuquisaca"
description: "Capa vectorial geonode:LineasChuquisaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/metadata.json"
    title: "Metadatos de geonode:LineasChuquisaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineasChuquisaca"
    alt_label:
      - "geonode:LineasChuquisaca"
      - "geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2814416
      sha256: "b6a059b706ecd8f1e8849da39ce44ffbb1938c828681c1fb252e407817ba4ee7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12543388
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 440547
      sha256: "f9f52b95c594711b8abd924a34b012fe9b2b6efaabb49ab48845f363f0384b6a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.069332, -20.441329, -64.078596, -18.694273]
---

# LineasChuquisaca

Capa vectorial geonode:LineasChuquisaca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineasChuquisaca`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14666
- **Extensión WGS84:** `[-65.069332, -20.441329, -64.078596, -18.694273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaschuquisaca`).
[^metadata]: Metadatos de geonode:LineasChuquisaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaschuquisaca/datapackage.json`).
