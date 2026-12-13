---
type: "Dataset"
title: "trafos"
description: "Capa vectorial geonode:trafos de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/metadata.json"
    title: "Metadatos de geonode:trafos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "trafos"
    alt_label:
      - "geonode:trafos"
      - "geodatosbolivia_mhe_geoportal_geonode_trafos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 375925
      sha256: "3314d4e5107790736a6da1d5cdbc4246319147fee9357d109930c62987bc2607"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5072487
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trafos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 118709
      sha256: "dd6e5d18fd1087f05b2a1506cb84c17a055a20887799059f79394ed7856e7b24"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040651, -19.857003, -66.202178, -16.529543]
---

# trafos

Capa vectorial geonode:trafos de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:trafos`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trafos`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4063
- **Extensión WGS84:** `[-69.040651, -19.857003, -66.202178, -16.529543]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trafos) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trafos`).
[^metadata]: Metadatos de geonode:trafos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trafos/datapackage.json`).
