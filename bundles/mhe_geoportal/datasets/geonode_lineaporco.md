---
type: "Dataset"
title: "LineaPorco"
description: "Capa vectorial geonode:LineaPorco de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaporco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaporco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/metadata.json"
    title: "Metadatos de geonode:LineaPorco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LineaPorco"
    alt_label:
      - "geonode:LineaPorco"
      - "geodatosbolivia_mhe_geoportal_geonode_lineaporco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaporco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23777
      sha256: "f3d6273fe7f16b01e787690ba13a142a096cdf07a2d89e3167190c8a7a1d539f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaporco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70276
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lineaporco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40343
      sha256: "fe5f3a50d0e17011747d40e8a858e5f5a19852a8255446ca0266192206bd0505"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.086821, -19.926174, -65.77402, -19.69727]
---

# LineaPorco

Capa vectorial geonode:LineaPorco de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LineaPorco`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lineaporco`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaporco)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-66.086821, -19.926174, -65.77402, -19.69727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lineaporco) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lineaporco`).
[^metadata]: Metadatos de geonode:LineaPorco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lineaporco/datapackage.json`).
