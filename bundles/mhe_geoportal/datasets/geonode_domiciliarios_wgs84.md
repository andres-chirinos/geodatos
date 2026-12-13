---
type: "Dataset"
title: "domiciliarios_WGS84"
description: "Capa vectorial geonode:domiciliarios_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/metadata.json"
    title: "Metadatos de geonode:domiciliarios_WGS84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "domiciliarios_WGS84"
    alt_label:
      - "geonode:domiciliarios_WGS84"
      - "geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21852912
      sha256: "c7582bea5fe546bedf90358266a7c743fcb173304a51c04a5749317ecf44ba63"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 144335170
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3779690
      sha256: "2f727f1ff1998ff438395d7bebeaffcf34b99367c332946e32bf77894f0148ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.96582, -18.549271, -64.250078, -16.429474]
---

# domiciliarios_WGS84

Capa vectorial geonode:domiciliarios_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:domiciliarios_WGS84`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 473355
- **Extensión WGS84:** `[-66.96582, -18.549271, -64.250078, -16.429474]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_domiciliarios_wgs84`).
[^metadata]: Metadatos de geonode:domiciliarios_WGS84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_domiciliarios_wgs84/datapackage.json`).
