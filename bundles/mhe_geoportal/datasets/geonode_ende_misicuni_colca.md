---
type: "Dataset"
title: "ENDE_Misicuni_Colca"
description: "Capa vectorial geonode:ENDE_Misicuni_Colca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/metadata.json"
    title: "Metadatos de geonode:ENDE_Misicuni_Colca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ENDE_Misicuni_Colca"
    alt_label:
      - "geonode:ENDE_Misicuni_Colca"
      - "geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14055
      sha256: "4ac34e0f55b2f50a61144fa21e3afcba3d0049fb9183d46bc3d21266008cc956"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65984
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21456
      sha256: "f7e0a68b633e03f3b327eee129597f267caab5620c3588a264bcd62e3912c614"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.263596, -17.40741, -66.225005, -17.312416]
---

# ENDE_Misicuni_Colca

Capa vectorial geonode:ENDE_Misicuni_Colca de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ENDE_Misicuni_Colca`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 233
- **Extensión WGS84:** `[-66.263596, -17.40741, -66.225005, -17.312416]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ende_misicuni_colca`).
[^metadata]: Metadatos de geonode:ENDE_Misicuni_Colca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ende_misicuni_colca/datapackage.json`).
