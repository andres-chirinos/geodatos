---
type: "Dataset"
title: "beni_lineaMT"
description: "Capa vectorial geonode:beni_lineaMT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_lineamt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/metadata.json"
    title: "Metadatos de geonode:beni_lineaMT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "beni_lineaMT"
    alt_label:
      - "geonode:beni_lineaMT"
      - "geodatosbolivia_mhe_geoportal_geonode_beni_lineamt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 939407
      sha256: "c064ddaede6d64f7c54ea50f91b0d3d736aabcf44dbbc036e1c2f2d22470129f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7395842
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 273741
      sha256: "1ed01f6d3c2d6da107d180ff016a8abd76fee8fcee97aa268d0f9cc044624d69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533241, -15.733219, -61.872672, -12.412108]
---

# beni_lineaMT

Capa vectorial geonode:beni_lineaMT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:beni_lineaMT`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_beni_lineamt`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19786
- **Extensión WGS84:** `[-67.533241, -15.733219, -61.872672, -12.412108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_lineamt) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_lineamt`).
[^metadata]: Metadatos de geonode:beni_lineaMT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_lineamt/datapackage.json`).
