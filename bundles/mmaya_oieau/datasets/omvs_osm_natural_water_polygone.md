---
type: "Dataset"
title: "OMVS_SW_OSM_natural_water_polygone"
description: "Capa vectorial omvs:OSM_natural_water_polygone de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/metadata.json"
    title: "Metadatos de omvs:OSM_natural_water_polygone en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_OSM_natural_water_polygone"
    alt_label:
      - "omvs:OSM_natural_water_polygone"
      - "geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2670748
      sha256: "01e1b792ce9b92912a28c86e3c3e4fdddc57a9ec167611a3894e65f2dbb431d8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6782186
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 318957
      sha256: "cd6d15edb1be79bfe65fbbf3166e167bef04730d637db529a6991b8b43550c3a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.508578, 10.518259, -6.461822, 17.389683]
---

# OMVS_SW_OSM_natural_water_polygone

Capa vectorial omvs:OSM_natural_water_polygone de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OSM_natural_water_polygone`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-16.508578, 10.518259, -6.461822, 17.389683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_natural_water_polygone`).
[^metadata]: Metadatos de omvs:OSM_natural_water_polygone en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_natural_water_polygone/datapackage.json`).
