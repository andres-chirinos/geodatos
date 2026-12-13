---
type: "Dataset"
title: "import_poligonos_7571"
description: "Capa vectorial abt:import_poligonos_7571 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_7571"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligonos_7571)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/metadata.json"
    title: "Metadatos de abt:import_poligonos_7571 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_poligonos_7571"
    alt_label:
      - "abt:import_poligonos_7571"
      - "geodatosbolivia_abt_geo_abt_import_poligonos_7571"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligonos_7571/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8244
      sha256: "cca635c51c798d8294cde2215890b7b12b85f64825f99daae552d2ea33116a53"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligonos_7571/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6024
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.555967, -17.50866, -65.55378, -17.506344]
---

# import_poligonos_7571

Capa vectorial abt:import_poligonos_7571 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_poligonos_7571`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_poligonos_7571`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_7571)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.555967, -17.50866, -65.55378, -17.506344]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligonos_7571) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_7571`).
[^metadata]: Metadatos de abt:import_poligonos_7571 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_7571/datapackage.json`).
