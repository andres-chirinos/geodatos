---
type: "Dataset"
title: "import_rodalp_6956"
description: "Capa vectorial abt:import_rodalp_6956 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodalp_6956"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodalp_6956)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/metadata.json"
    title: "Metadatos de abt:import_rodalp_6956 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodalp_6956"
    alt_label:
      - "abt:import_rodalp_6956"
      - "geodatosbolivia_abt_geo_abt_import_rodalp_6956"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodalp_6956/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10508
      sha256: "429d809c894f2aa1640158e5944ed59836de32584f8373e86df881b0c870ed54"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodalp_6956/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15611
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.660717, -17.663637, -63.636009, -17.637273]
---

# import_rodalp_6956

Capa vectorial abt:import_rodalp_6956 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodalp_6956`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodalp_6956`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodalp_6956)[^archive]
- **Fecha de archivado:** `2026-11-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-63.660717, -17.663637, -63.636009, -17.637273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodalp_6956) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodalp_6956`).
[^metadata]: Metadatos de abt:import_rodalp_6956 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodalp_6956/datapackage.json`).
